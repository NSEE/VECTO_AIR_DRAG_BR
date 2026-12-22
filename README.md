VECTO_Air_Drag_BR
=================
  * Version    : VECTO_Air_Drag_BR_1.0, based on VECTO Air Drag 3.3.5 (European Commission)
  * Adapted    : for Brazil by Instituto Mauá de Tecnologia
  * Original   : Copyright 2014 European Commission. Developed by TU-Graz & JRC, on behalf of DG CLIMA
  * License    : EUPL (see `COPYING.txt`)
--------

A Constant Speed Evaluation tool for air drag tests performed on heavy-duty vehicles.
It evaluates the misalignment (calibration) test and the low speed – high speed – low speed
test sequence, calculates the CdxA value and generates the AirDrag component XML for VECTO.

## Table of Contents:
- [Installation](#installation)
- [Usage](#usage)
- [Differences to the European version](#differences-to-the-european-version)
- [Support](#support)
- [Building and releasing](#building-and-releasing)

## INSTALLATION:
The application is "portable": no installation and no administration rights are needed.
Unzip the release package (`YYYY_MM_DD-VECTO_Air_Drag_BR_<version>.zip`) anywhere and
start `AirDrag.exe`. No license file is needed.

### Prerequisites:
  * Windows
  * .NET Framework 4.8 (included in current Windows 10 and 11 versions)

On the first start the application creates the folder `config` (preferences and file
history) next to `AirDrag.exe` and shows a welcome window.

## USAGE:
Read the user manual `Docs/VECTO_AirDrag_UserManual_BR_1.0.pdf` (also available in the
menu Help > User Manual). Section 6.7 of the manual summarises the differences to the
European version. The release notes are in `Docs/VECTO_AirDrag_ReleaseNotes.pdf`
and in `CHANGES.md`.

Example input data for a test track in the southern hemisphere are provided in the folder
`DemoData` (job file `Evaluation_IHR.csjob.json`, hemisphere South). The data are synthetic
and intended for demonstration and testing only, not for certification.

The tool can also run without the user interface (direct start). It loads the job,
runs the calibration and the evaluation and closes:

    AirDrag.exe <Jobfile.csjob.json> [<Output folder>\]

Without an output folder, the results are written to the subfolder `Results` of the
job file folder.

## DIFFERENCES TO THE EUROPEAN VERSION:
  * **Hemisphere of the test track (mandatory):** select North or South in the main window
    (job property `southern_hemisphere`), in declaration and engineering mode.
    The calculation is refused while no hemisphere is selected, also for job files of
    older versions.
  * **Latitudes:** latitudes on the southern hemisphere must be negative. The calculation
    stops if the sign of a latitude does not match the selected hemisphere.
  * **UTM coordinates:** South uses the UTM false northing of 10 000 000 m, so "Lat (UTM)"
    in the output files is positive. The CdxA value does not depend on this setting.
  * **Headings around 0°/360°:** test tracks aligned north–south (headings around 0°/360°)
    are evaluated correctly.
  * **Version:** the application is named VECTO_Air_Drag_BR_<version> (window titles, log,
    output files, job files and `AppVersion` of the XML for VECTO).

See `CHANGES.md` for the full list of changes.

## SUPPORT:
  * Issues: https://github.com/NSEE/VECTO_AIR_DRAG_BR/issues (see
    `Docs/GitHub Issues Quick Start Guide.pdf`; the repository is public, so do not attach
    confidential test data)
  * Brazil: clayton@maua.br
  * Methodology and European version: jrc-vecto@ec.europa.eu

## BUILDING AND RELEASING:
See `BUILD.md`.
