# Public build info

Every public app or game gets a small accessible ⓘ in the top-left of its landing or start screen. Opening it shows the public build label and exact Git revision. Use the date and time of the released commit in Europe/Riga, not the current browser time, worktree date, or an identifier copied from a prior build. An unstamped local copy must say that it is not published.

The default scheme starts at `public_v1_DDMMYYYY_HH.MM`. For example, a v1 release committed at 11:34 Riga time on 4 December 2026 appears as `public_v1_04122026_11.34`. The full SHA distinguishes builds made in the same minute.

For static apps, use a disclosure (native details/summary works without JavaScript). Place this in the start-screen header and style it as a discreet top-left control:

```html
<details class="build-info">
  <summary aria-label="Build information"><span aria-hidden="true">ⓘ</span></summary>
  <div>
    <strong>Build information</strong>
    <code><!-- public-build-label -->Unstamped preview<!-- /public-build-label --></code>
    <code><!-- public-build-revision -->Not a published release<!-- /public-build-revision --></code>
  </div>
</details>
```

The default GitHub Pages workflow stamps a staged copy of `site/index.html` from the exact checkout; nothing is written back into source. Keep placeholders out of JavaScript and make sure opening the info does not disrupt gameplay. Other build systems may inject equivalent metadata using their own verified build step. Test one phone-width and one desktop-width screen, test keyboard access, and check the public revision after D. When reporting a screenshot, open ⓘ so the version is visible.
