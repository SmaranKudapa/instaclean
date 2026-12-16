import Foundation

/// Keeps the Instaclean userscript up to date.
///
/// The app ships with a copy of `instaclean.user.js`. On launch (and when the
/// app comes back to the foreground, at most once an hour) it downloads the
/// latest copy from the GitHub repo. A newer `@version` is saved and used from
/// then on, so script fixes reach the app without reinstalling it.
final class ScriptStore {
    static let remoteURL = URL(string: "https://raw.githubusercontent.com/SmaranKudapa/Instaclean/main/instaclean.user.js")!

    private let defaults = UserDefaults.standard
    private let lastCheckKey = "instaclean.lastScriptCheck"

    private var cacheURL: URL {
        let base = FileManager.default.urls(for: .applicationSupportDirectory, in: .userDomainMask)[0]
        return base.appendingPathComponent("instaclean.user.js")
    }

    private var bundled: String {
        guard let url = Bundle.main.url(forResource: "instaclean.user", withExtension: "js"),
              let text = try? String(contentsOf: url, encoding: .utf8) else { return "" }
        return text
    }

    /// The newest script available on this device (downloaded copy or the one inside the app).
    func current() -> String {
        let shipped = bundled
        if let cached = try? String(contentsOf: cacheURL, encoding: .utf8),
           Self.isValid(cached),
           Self.compare(Self.version(of: cached), Self.version(of: shipped)) > 0 {
            return cached
        }
        return shipped
    }

    func currentVersion() -> String {
        Self.version(of: current()).map(String.init).joined(separator: ".")
    }

    /// Downloads the latest script. Calls `completion` on the main thread with
    /// the new script text only if it is newer than what the app is using.
    func checkForUpdate(force: Bool = false, completion: @escaping (String?) -> Void) {
        if !force, let last = defaults.object(forKey: lastCheckKey) as? Date,
           Date().timeIntervalSince(last) < 3600 {
            completion(nil)
            return
        }
        defaults.set(Date(), forKey: lastCheckKey)

        var request = URLRequest(url: Self.remoteURL, cachePolicy: .reloadIgnoringLocalCacheData, timeoutInterval: 20)
        request.setValue("no-cache", forHTTPHeaderField: "Cache-Control")

        URLSession.shared.dataTask(with: request) { [weak self] data, response, _ in
            var result: String?
            if let self = self,
               let http = response as? HTTPURLResponse, http.statusCode == 200,
               let data = data,
               let text = String(data: data, encoding: .utf8),
               Self.isValid(text),
               Self.compare(Self.version(of: text), Self.version(of: self.current())) > 0 {
                try? FileManager.default.createDirectory(
                    at: self.cacheURL.deletingLastPathComponent(),
                    withIntermediateDirectories: true
                )
                try? text.write(to: self.cacheURL, atomically: true, encoding: .utf8)
                result = text
            }
            DispatchQueue.main.async { completion(result) }
        }.resume()
    }

    // MARK: - Helpers

    static func isValid(_ text: String) -> Bool {
        text.contains("==UserScript==") && text.contains("@name") && text.contains("Instaclean")
    }

    static func version(of text: String) -> [Int] {
        guard let range = text.range(of: #"@version\s+[0-9][0-9.]*"#, options: .regularExpression) else {
            return [0]
        }
        let raw = text[range].replacingOccurrences(of: "@version", with: "")
            .trimmingCharacters(in: .whitespaces)
        return raw.split(separator: ".").map { Int($0) ?? 0 }
    }

    /// Returns 1 if a > b, -1 if a < b, 0 if equal.
    static func compare(_ a: [Int], _ b: [Int]) -> Int {
        let count = max(a.count, b.count)
        for i in 0..<count {
            let x = i < a.count ? a[i] : 0
            let y = i < b.count ? b[i] : 0
            if x != y { return x > y ? 1 : -1 }
        }
        return 0
    }
}
