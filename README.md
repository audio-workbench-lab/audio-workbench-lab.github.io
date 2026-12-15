# Audio Workbench Lab Pages site

Static compatibility documentation for the Audio Workbench Lab workshop.

Intended public URLs:

- `https://audio-workbench-lab.github.io/`
- `https://audio-workbench-lab.github.io/audio-workbench/compatibility.html`
- `https://audio-workbench-lab.github.io/audio-workbench/download-control.html`

The site contains documentation and two explicit browser controls. The
compatibility page loads a short same-origin text canary into its rendered
status. The download-control page requests a small Python setup helper once
through a same-origin HTML download link; the page does not execute the
downloaded file. It has no credentials, analytics, or server-side components.
