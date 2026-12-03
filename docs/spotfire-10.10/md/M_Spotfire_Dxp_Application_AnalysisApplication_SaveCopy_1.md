# AnalysisApplicationSaveCopy Method (String, DocumentSaveSettings)

| AnalysisApplicationSaveCopy Method (String, DocumentSaveSettings) | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Saves a copy of the currently loaded document to the specified

            file name.Namespace:[Spotfire.Dxp.Application](N_Spotfire_Dxp_Application.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[AnalysisApplication Class](T_Spotfire_Dxp_Application_AnalysisApplication.md)SaveCopy Overload[Spotfire.Dxp.Application Namespace](N_Spotfire_Dxp_Application.md)