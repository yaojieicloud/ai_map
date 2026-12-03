# AnalysisApplicationSaveCopy Method (String, DocumentSaveSettings)

| AnalysisApplicationSaveCopy Method (String, DocumentSaveSettings) | Spotfire 15.1 API Reference |
| --- | --- |
Saves a copy of the currently loaded document to the specified

            file name.Namespace:[Spotfire.Dxp.Application](N_Spotfire_Dxp_Application.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public void SaveCopy( string fileName, DocumentSaveSettings settings )
```

##### Parameters
fileNameType:SystemStringThe name of the file to save.settingsType:[Spotfire.Dxp.ApplicationDocumentSaveSettings](T_Spotfire_Dxp_Application_DocumentSaveSettings.md)Controls some aspects of how the document is saved.

            For instance whether a configuration block is embedded.
## Remarks

---
Does not update DocumentOrigin et al

            Will overwrite an existing file (if permissions allows this).
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[AnalysisApplication Class](T_Spotfire_Dxp_Application_AnalysisApplication.md)SaveCopy Overload[Spotfire.Dxp.Application Namespace](N_Spotfire_Dxp_Application.md)