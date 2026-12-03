# AnalysisApplicationDocumentChanged Event

| AnalysisApplicationDocumentChanged Event | Spotfire 15.1 API Reference |
| --- | --- |
Occurs when the[Document](P_Spotfire_Dxp_Application_AnalysisApplication_Document.md)property has changed. That is, the document has been closed or a new document has been opened.Namespace:[Spotfire.Dxp.Application](N_Spotfire_Dxp_Application.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public event EventHandler<DocumentChangedEventArgs> DocumentChanged
```

##### Value
Type:SystemEventHandler[DocumentChangedEventArgs](T_Spotfire_Dxp_Application_DocumentChangedEventArgs.md)
## Remarks

---
This event is not raised when changes to the document is made. For instance when a visualization is

            added or when a filter is changed. To listen to such events an[ExternalEventManager](T_Spotfire_Dxp_Framework_DocumentModel_ExternalEventManager.md)must be used.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[AnalysisApplication Class](T_Spotfire_Dxp_Application_AnalysisApplication.md)[Spotfire.Dxp.Application Namespace](N_Spotfire_Dxp_Application.md)