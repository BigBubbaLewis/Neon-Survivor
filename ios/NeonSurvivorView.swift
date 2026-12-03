//
//  NeonSurvivorView.swift
//  Drop-in SwiftUI screen that runs Neon Survivor: Apocalypse inside your app.
//
//  Setup:
//   1. Drag neon_survivor.html and this file into your Xcode project
//      (tick "Copy items if needed" and your app target).
//   2. Show the game from anywhere in your app, for example:
//
//        @State private var playing = false
//        Button("Play Neon Survivor") { playing = true }
//            .fullScreenCover(isPresented: $playing) {
//                NeonSurvivorView { playing = false }
//            }
//
//  The game saves gold and unlocks on the device automatically.
//  Tapping EXIT GAME on the game's main menu calls onExit.
//

import SwiftUI
import WebKit

struct NeonSurvivorView: View {
    var onExit: () -> Void = {}

    var body: some View {
        NeonSurvivorWebView(onExit: onExit)
            // The game stays inside the safe area (clear of the notch and home bar);
            // the edges around it are filled black.
            .background(Color(red: 0.02, green: 0.03, blue: 0.06).ignoresSafeArea())
            .statusBarHidden(true)
            .persistentSystemOverlays(.hidden)
    }
}

struct NeonSurvivorWebView: UIViewRepresentable {
    var onExit: () -> Void

    func makeCoordinator() -> Coordinator { Coordinator(onExit: onExit) }

    func makeUIView(context: Context) -> WKWebView {
        let config = WKWebViewConfiguration()
        config.allowsInlineMediaPlayback = true
        config.mediaTypesRequiringUserActionForPlayback = []
        config.websiteDataStore = .default()                 // keeps saves between launches
        config.userContentController.add(context.coordinator, name: "neon")

        let web = WKWebView(frame: .zero, configuration: config)
        web.isOpaque = false
        web.backgroundColor = .clear
        web.scrollView.backgroundColor = .clear
        web.scrollView.isScrollEnabled = false
        web.scrollView.bounces = false
        web.scrollView.contentInsetAdjustmentBehavior = .never
        web.allowsLinkPreview = false
        #if DEBUG
        if #available(iOS 16.4, *) { web.isInspectable = true }  // Safari > Develop for debugging
        #endif

        if let url = Bundle.main.url(forResource: "neon_survivor", withExtension: "html") {
            web.loadFileURL(url, allowingReadAccessTo: url.deletingLastPathComponent())
        } else {
            assertionFailure("neon_survivor.html is missing from the app bundle. Add it to your target.")
        }
        return web
    }

    func updateUIView(_ uiView: WKWebView, context: Context) {}

    static func dismantleUIView(_ uiView: WKWebView, coordinator: Coordinator) {
        uiView.configuration.userContentController.removeScriptMessageHandler(forName: "neon")
    }

    final class Coordinator: NSObject, WKScriptMessageHandler {
        let onExit: () -> Void
        init(onExit: @escaping () -> Void) { self.onExit = onExit }

        func userContentController(_ controller: WKUserContentController, didReceive message: WKScriptMessage) {
            if message.name == "neon", (message.body as? String) == "exit" {
                DispatchQueue.main.async { self.onExit() }
            }
        }
    }
}
