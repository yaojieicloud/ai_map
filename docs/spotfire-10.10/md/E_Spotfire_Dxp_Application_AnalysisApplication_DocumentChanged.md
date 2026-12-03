# AnalysisApplicationDocumentChanged Event

| AnalysisApplicationDocumentChanged Event | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Occurs when the[Document](P_Spotfire_Dxp_Application_AnalysisApplication_Document.md)property has changed. That is, the document has been closed or a new document has been opened.Namespace:[Spotfire.Dxp.Application](N_Spotfire_Dxp_Application.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[AnalysisApplication Class](T_Spotfire_Dxp_Application_AnalysisApplication.md)[Spotfire.Dxp.Application Namespace](N_Spotfire_Dxp_Application.md)