# AnalysisApplicationClose Method

| AnalysisApplicationClose Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Closes the currently opened Document, if any.

            A[DocumentClosing](E_Spotfire_Dxp_Application_AnalysisApplication_DocumentClosing.md)event is raised before the document is closed.

            If the close is not canceled, all close actions added to the[ClosingEventArgsT](T_Spotfire_Dxp_Framework_DocumentModel_ClosingEventArgs_1.md)are invoked before the document is closed.Namespace:[Spotfire.Dxp.Application](N_Spotfire_Dxp_Application.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public bool Close()
```

##### Return Value
Type:Booleantrueif the document was closed, false otherwise. If no Document

            is opened when this method is called,falseis returned.
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[AnalysisApplication Class](T_Spotfire_Dxp_Application_AnalysisApplication.md)[Spotfire.Dxp.Application Namespace](N_Spotfire_Dxp_Application.md)