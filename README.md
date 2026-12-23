# Infinito.Nexus Presentation 🚀
[![GitHub Sponsors](https://img.shields.io/badge/Sponsor-GitHub%20Sponsors-blue?logo=github)](https://github.com/sponsors/kevinveenbirkenbach) [![Patreon](https://img.shields.io/badge/Support-Patreon-orange?logo=patreon)](https://www.patreon.com/c/kevinveenbirkenbach) [![Buy Me a Coffee](https://img.shields.io/badge/Buy%20me%20a%20Coffee-Funding-yellow?logo=buymeacoffee)](https://buymeacoffee.com/kevinveenbirkenbach) [![PayPal](https://img.shields.io/badge/Donate-PayPal-blue?logo=paypal)](https://s.veen.world/paypaldonate)


This is a **[Reveal.js](https://revealjs.com/)**-based presentation for **Infinito.Nexus** showcasing the platform's key features, benefits, and target audiences. It provides a comprehensive overview specifically designed for:

- **Users** 👨‍💻
- **Investors** 💰
- **Customers** 💼
- **Developers** 💻

### Overview
This presentation is intended to introduce **Infinito.Nexus** and highlight its functionalities, use cases, and benefits across different user groups. Whether you're a user, investor, customer, or developer, this presentation will help you understand how Infinito.Nexus can simplify infrastructure management and empower your organization.

### Installation 📦
To install the presentation, use **Kevin's Package Manager** under the alias `infinito-presentation`.

1. **Install Kevin's Package Manager**:
   You can install it from [here](https://github.com/kevinveenbirkenbach/package-manager).

2. **Install Infinito.Nexus Presentation**:
   Once you have the package manager installed, run the following command to install the presentation:

   ```bash
   pkgmgr install infinito-presentation
   ```

   This will set up everything you need, including the necessary dependencies and files to run the presentation.

### Features ✨
- **Fully automated slides** showcasing **Infinito.Nexus**.
- A dedicated deck per audience: users, investors, customers, and developers, built from shared slides.
- Integrated **Markdown** and **Jinja2 templates** for dynamic content rendering.
- **Responsive** and visually appealing using **Reveal.js** with **black theme**.

### How to Run 💻
Once installed, simply run:

```bash
infinito-presentation up
```

This will start a **Flask** server hosting the Reveal.js presentation at `http://localhost:5000`.

The start page asks for the audience. Each audience has its own deck, reachable directly under `/user`, `/investor`, `/customer` and `/developer`. The slides of each deck and their order are defined under `audiences` in [config.yml](config.yml).

### Deployment 🚢
On an Infinito.Nexus server the role [web-app-navigator](https://github.com/infinito-nexus/core/tree/main/roles/web-app-navigator) installs this repository with the package manager and deploys the presentation.

### Contributing 💡
Feel free to fork, improve, and contribute to this presentation! If you have any questions or suggestions, feel free to open an issue or submit a pull request.

---

For more information, check out the official Infinito.Nexus website: [infinito.nexus](https://infinito.nexus)