# AnalysisApplicationClose Method

| AnalysisApplicationClose Method | Spotfire 15.1 API Reference |
| --- | --- |
Closes the currently opened Document, if any.

            A[DocumentClosing](E_Spotfire_Dxp_Application_AnalysisApplication_DocumentClosing.md)event is raised before the document is closed.

            If the close is not canceled, all close actions added to the[ClosingEventArgsT](T_Spotfire_Dxp_Framework_DocumentModel_ClosingEventArgs_1.md)are invoked before the document is closed.Namespace:[Spotfire.Dxp.Application](N_Spotfire_Dxp_Application.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[AnalysisApplication Class](T_Spotfire_Dxp_Application_AnalysisApplication.md)[Spotfire.Dxp.Application Namespace](N_Spotfire_Dxp_Application.md)