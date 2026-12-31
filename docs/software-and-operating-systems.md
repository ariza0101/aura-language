# Aura desktop software and operating-system ambitions

## Mission

Aura should eventually be suitable for building complete desktop applications, professional creative tools, developer tools, system utilities, and operating-system components. The language should offer high-level productivity while retaining a path to native performance and low-level control.

This document describes goals. Aura's current interpreter is not a desktop application framework, native compiler, kernel, or operating system.

## 1. Desktop application framework

- Cross-platform window and application lifecycle APIs.
- Native menus, toolbars, status bars, dialogs, notifications, and system trays.
- Multi-window and multi-document applications.
- Tabs, docks, panels, split views, command palettes, and keyboard shortcuts.
- Declarative and imperative UI options.
- Reusable components, themes, design tokens, icons, typography, and responsive layouts.
- Accessibility APIs, keyboard navigation, screen-reader support, high contrast, and reduced motion.
- Native controls where appropriate and custom GPU-rendered controls where needed.
- Drag and drop, clipboard, file pickers, printing, and rich text.
- Internationalisation, localisation, right-to-left layouts, and input method support.
- Touch, pen, gamepad, mouse, and keyboard input.
- Data grids, charts, trees, code editors, rich text editors, and visualisation components.
- UI automation and accessibility inspection APIs.
- Hot reload for development and reliable release builds.

## 2. Professional desktop software

Aura should be capable of building applications such as:

- Text editors, word processors, spreadsheets, presentation tools, and note apps.
- IDEs, code editors, debuggers, terminals, database clients, and API tools.
- Image editors, vector graphics tools, photo catalogues, and illustration apps.
- Video editors, motion graphics tools, compositors, and media encoders.
- Audio workstations, waveform editors, synthesiser interfaces, and podcast tools.
- 3D modelling, sculpting, rigging, animation, CAD, and simulation applications.
- Game launchers, game editors, mod managers, and asset browsers.
- Browsers, mail clients, calendars, messaging apps, and collaboration tools.
- Accounting, inventory, point-of-sale, project management, and business applications.
- Scientific visualisation, data analysis, mapping, and engineering software.
- Backup tools, file managers, archive managers, and system monitors.
- Remote desktop clients, secure communication tools, and network utilities.

## 3. Operating-system development

Long-term goal: Aura should be usable for systems programming and, with a suitable low-level subset and runtime strategy, operating-system components.

Potential capabilities:
- Kernel and driver development through a restricted, auditable systems subset.
- Boot and startup components.
- Process and thread management.
- Virtual memory and memory allocators.
- Filesystem implementations and storage drivers.
- Device I/O and hardware abstraction layers.
- Interrupt and timer handling.
- Networking stack components.
- Security boundaries, permissions, and capability systems.
- System calls and stable ABI design.
- User-space services and daemons.
- Shells, command-line tools, and system utilities.
- Window managers, compositors, and desktop shells.
- Package and update systems.
- Crash reporting, tracing, diagnostics, and recovery tooling.
- Virtualisation and emulation integrations.

Kernel code must have predictable runtime behaviour, explicit memory and concurrency rules, minimal hidden allocation, auditable unsafe operations, and strong hardware-level testing. High-level runtime services must not be assumed to work before the kernel can support them.

## 4. Aura desktop environment concept

A possible future Aura-powered desktop environment could include:
- Window manager and compositor.
- Desktop shell, taskbar, launcher, notifications, and workspaces.
- File manager and search.
- Settings and device management.
- App store/package browser.
- Terminal and developer tools.
- Accessibility and input settings.
- Display, audio, network, and power management.
- User accounts and permission controls.
- Backup, restore, updates, and recovery.

This is an ecosystem direction, not a promise to replace Windows, macOS, or Linux.

## 5. Native APIs and interoperability

- FFI for C-compatible libraries and platform APIs.
- Bindings to Windows, macOS, and Linux APIs where licensing and platform rules permit.
- COM/WinRT and .NET interop exploration on Windows.
- Objective-C/Swift interop exploration on Apple platforms.
- POSIX and Linux system interfaces.
- Native library packaging and ABI compatibility policy.
- Plugin APIs with version checks and safe loading rules.
- Existing application and file-format interoperability.

## 6. Installation, updates, and distribution

- Signed application packages.
- Installers, uninstallers, portable application bundles, and update channels.
- Dependency bundling and system dependency checks.
- Code signing and notarisation workflows where required.
- Crash-safe updates, rollback, and recovery.
- Enterprise deployment and managed configuration.
- Reproducible build metadata and software bills of materials.

## 7. Quality requirements

- Unit, integration, UI automation, accessibility, compatibility, and performance tests.
- Memory, CPU, startup, responsiveness, and battery profiling.
- Crash diagnostics and symbol-aware stack traces.
- Secure update and dependency verification.
- Explicit permissions for files, network, devices, and system capabilities.
- Platform compatibility matrices and real hardware validation.

## 8. Engineering reality

Aura should not attempt to implement an operating system, office suite, browser, video editor, and game engine simultaneously. Build the language and runtime first, then reusable platform libraries, then flagship applications. Use mature native libraries and platform APIs where they are more reliable than reimplementing everything.
