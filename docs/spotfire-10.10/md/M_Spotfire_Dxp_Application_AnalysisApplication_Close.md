# AnalysisApplicationClose Method

| AnalysisApplicationClose Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Closes the currently opened Document, if any.

            A[DocumentClosing](E_Spotfire_Dxp_Application_AnalysisApplication_DocumentClosing.md)event is raised before the document is closed.

            If the close is not canceled, all close actions added to the[ClosingEventArgsT](T_Spotfire_Dxp_Framework_DocumentModel_ClosingEventArgs_1.md)are invoked before the document is closed.Namespace:[Spotfire.Dxp.Application](N_Spotfire_Dxp_Application.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[AnalysisApplication Class](T_Spotfire_Dxp_Application_AnalysisApplication.md)[Spotfire.Dxp.Application Namespace](N_Spotfire_Dxp_Application.md)