# AnalysisApplicationSaveAs Method (String, DocumentSaveSettings)

| AnalysisApplicationSaveAs Method (String, DocumentSaveSettings) | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Saves the currently loaded document to the specified

            file name.Namespace:[Spotfire.Dxp.Application](N_Spotfire_Dxp_Application.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public void SaveAs( string fileName, DocumentSaveSettings settings )
```

##### Parameters
fileNameType:SystemStringThe name of the file to save.settingsType:[Spotfire.Dxp.ApplicationDocumentSaveSettings](T_Spotfire_Dxp_Application_DocumentSaveSettings.md)Controls some aspects of how the document is saved.

            For instance whether a configuration block is embedded.
## Remarks

---
Will overwrite an existing file (if permissions allow this).
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[AnalysisApplication Class](T_Spotfire_Dxp_Application_AnalysisApplication.md)SaveAs Overload[Spotfire.Dxp.Application Namespace](N_Spotfire_Dxp_Application.md)