NEON SURVIVOR - iOS APP VERSION
================================

FILES
  neon_survivor.html       The game, set up for iPhone/iPad. This is what goes in your app.
  NeonSurvivorView.swift   A SwiftUI screen that runs the game inside your app.
  build_ios.py             Rebuilds neon_survivor.html from the original game file.

  ../neon_survivor_apocalypse.html is the ORIGINAL desktop/browser version.
  Keep upgrading the original, then run build_ios.py to update the iOS copy.


ADDING IT TO YOUR APP (Xcode, on a Mac)
  1. Drag neon_survivor.html and NeonSurvivorView.swift into your project navigator.
     Tick "Copy items if needed" and make sure your app target is ticked.
  2. Open the game from any screen:

       @State private var playing = false

       Button("Play Neon Survivor") { playing = true }
           .fullScreenCover(isPresented: $playing) {
               NeonSurvivorView { playing = false }
           }

  3. Build and run. EXIT GAME on the game's main menu closes the game.

  Requires iOS 16 or later. On older iOS versions, delete the
  ".persistentSystemOverlays(.hidden)" line in NeonSurvivorView.swift.

  If your app uses UIKit instead of SwiftUI:
       let vc = UIHostingController(rootView: NeonSurvivorView { [weak self] in
           self?.dismiss(animated: true)
       })
       vc.modalPresentationStyle = .fullScreen
       present(vc, animated: true)


WHAT IS DIFFERENT FROM THE ORIGINAL
  - "Tap to start" and touch instructions instead of keyboard hints
  - FULLSCREEN button replaced by EXIT GAME (only shown inside the app)
  - No text selection, long-press menus or rubber-band scrolling
  - Sound resumes properly after the app comes back from the background
  - Works fully offline; gold and unlocks save on the device


APP STORE NOTES
  - The game is bundled inside the app and never downloads code, which keeps
    it in line with App Store Review Guideline 2.5.2 (apps must be self-contained).
  - Your App Store listing should mention the game if it is a main feature.
  - Hidden cheat menu: tap the NEON SURVIVOR logo on the main menu 7 times
    quickly (a countdown appears from the 4th tap). Runs that use cheats
    are tagged CHEATED in the mission history.
