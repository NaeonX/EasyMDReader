[Setup]
AppId={{8B1BDF34-0D8F-4D4F-9A95-5D5EC6D1C6A7}
AppName=EasyMDReader
AppVersion=0.3.3
AppPublisher=EasyMDReader
AppPublisherURL=https://github.com/
AppSupportURL=https://github.com/
AppUpdatesURL=https://github.com/
DefaultDirName={autopf}\EasyMDReader
DefaultGroupName=EasyMDReader
DisableProgramGroupPage=yes
ArchitecturesAllowed=x64compatible
ArchitecturesInstallIn64BitMode=x64compatible
PrivilegesRequired=admin
Compression=lzma2
SolidCompression=yes
WizardStyle=modern
SetupIconFile=assets\app.ico
UninstallDisplayIcon={app}\EasyMDReader_x64.exe
OutputDir=dist
OutputBaseFilename=EasyMDReader_v0.3.3_AMDx64_installer

[Languages]
Name: "english"; MessagesFile: "compiler:Default.isl"

[Tasks]
Name: "desktopicon"; Description: "Create a desktop shortcut"; GroupDescription: "Additional icons:"; Flags: unchecked

[Files]
Source: "dist\EasyMDReader_x64\*"; DestDir: "{app}"; Flags: ignoreversion recursesubdirs createallsubdirs; Excludes: "*.bak"

[Icons]
Name: "{group}\EasyMDReader"; Filename: "{app}\EasyMDReader_x64.exe"
Name: "{autodesktop}\EasyMDReader"; Filename: "{app}\EasyMDReader_x64.exe"; Tasks: desktopicon

[Run]
Filename: "{app}\EasyMDReader_x64.exe"; Description: "Launch EasyMDReader"; Flags: nowait postinstall skipifsilent
