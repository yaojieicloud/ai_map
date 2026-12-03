# AnalysisApplicationSave Method (String, DocumentSaveSettings)

| AnalysisApplicationSave Method (String, DocumentSaveSettings) | Spotfire 15.1 API Reference |
| --- | --- |

Note: This API is now obsolete.
Saves the currently opened Document, if any, to the file given byfileName.Namespace:[Spotfire.Dxp.Application](N_Spotfire_Dxp_Application.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
[ObsoleteAttribute("Use Save() or SaveAs(string, DocumentSaveSettings) instead.")] public virtual void Save( string fileName, DocumentSaveSettings settings )
```

##### Parameters
fileNameType:SystemStringThe name of the file to save.settingsType:[Spotfire.Dxp.ApplicationDocumentSaveSettings](T_Spotfire_Dxp_Application_DocumentSaveSettings.md)Controls some aspects of how the document is saved. 

            For instance if a configuration block is embedded.
## Version Information

---

##### 
Obsolete (compiler warning) in 15.1Obsolete (compiler warning) in 15.0Obsolete (compiler warning) in 14.8Obsolete (compiler warning) in 14.7Obsolete (compiler warning) in 14.6Obsolete (compiler warning) in 14.5Obsolete (compiler warning) in 14.4Obsolete (compiler warning) in 14.3Obsolete (compiler warning) in 14.2Obsolete (compiler warning) in 14.1Obsolete (compiler warning) in 14.0Obsolete (compiler warning) in 12.5Obsolete (compiler warning) in 12.4Obsolete (compiler warning) in 12.3Obsolete (compiler warning) in 12.2Obsolete (compiler warning) in 12.1
## See Also

---

##### Reference
[AnalysisApplication Class](T_Spotfire_Dxp_Application_AnalysisApplication.md)Save Overload[Spotfire.Dxp.Application Namespace](N_Spotfire_Dxp_Application.md)