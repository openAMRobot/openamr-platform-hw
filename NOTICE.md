# Notice

OpenAMRobot and OpenAMR are project names maintained by the OpenAMRobot organization.

This repository contains the **hardware documentation** for the OpenAMRobot mobile base:
electrical wiring and pinouts, power distribution, sensor and motor-control notes, the bill
of materials, and safety documentation.

## Project Ownership

The OpenAMRobot organization maintains this repository and its project direction.
Contributors retain visibility and attribution through GitHub commits, Pull Requests, and
release notes where applicable. Contributions are accepted under the terms in
`CONTRIBUTING.md` and the repository `LICENSE`.

## Licensing summary

- Documentation, notes, and BOM: **MIT** (Copyright (c) 2026 OpenAMRobot) — see `LICENSE`.
- Hardware design files (CAD/schematics/PCB): planned **CERN-OHL-P-2.0** when added
  (directories are currently empty placeholders).

## Third-Party Material

Component datasheets, vendor part numbers, and manufacturer names referenced in the BOM and
electrical docs remain the property of their respective owners and are cited for
identification only. Do not add third-party design files, datasheets, or assets unless their
license permits redistribution and it is clearly documented here.

### Purchased components in `mechanical/cad/OpenAMRobot_2.0_rev4.6`

The full assembly STEP files of hardware rev 4.6 issue 8 contain bodies of purchased components (castors,
lift column, hub motors and drives, computers, DIN rail devices, connectors, fasteners). They are there
so that the assembly can be checked for fit; they are not OpenAMRobot design files and are not relicensed.
Maker names and part numbers are cited for identification only. The maker or distributor page of each
item is linked in the BOM exports in `06_BOM` of that folder. No data sheet of a maker is redistributed
in that folder.

Makers of components shown in the model: ABB, ARCOL / Ohmite, Blickle, Blue Sea Systems, Coolgear, Daly,
DFRobot, DOLD, Eaton (Bussmann series), EXSYS, Finder, Getac, igus, KamamiLabs, L-com, Mean Well, Mersen, MISUMI,
Molex, Nord-Lock, NVIDIA, Panduit, Phoenix Contact, Pilz, Schneider Electric, Seeed Studio, Siemens, SLAMTEC, WAGO,
Weidmueller, ZLTECH.

The redistribution terms of these component bodies were not checked one by one for this interim release.
A rights holder who objects can write to info@botshare.ai; the body is then replaced by a link to the maker's download.

## Related repositories

- `openamr-platform-fw` — Teensy motor-control firmware.
- `openamr-platform-sw` — ROS 2 software (description, Gazebo, Nav2, docking).

## Botshare LTD and project ownership

OpenAMRobot is a project initiated, operated, and controlled by **Botshare LTD**, Company ID HE479056, Chrysanthou Mylona 1, Panayides Building, Office 1, 3030 Limassol, Cyprus (info@botshare.ai; https://botshare.ai).

Copyright and transferable economic rights in original OpenAMRobot material are owned by Botshare LTD or used by it under applicable agreements. Accepted external contributions are governed by the OpenAMRobot Contributor Agreement. Botshare LTD does not claim ownership of third-party material; all authentic upstream ownership, licence, patent, attribution, and modification notices remain effective.
