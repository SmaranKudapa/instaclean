import SwiftUI

@main
struct InstacleanApp: App {
    var body: some Scene {
        WindowGroup {
            BrowserView()
                .ignoresSafeArea()
        }
    }
}

struct BrowserView: UIViewControllerRepresentable {
    func makeUIViewController(context: Context) -> BrowserViewController {
        BrowserViewController()
    }

    func updateUIViewController(_ uiViewController: BrowserViewController, context: Context) {}
}
