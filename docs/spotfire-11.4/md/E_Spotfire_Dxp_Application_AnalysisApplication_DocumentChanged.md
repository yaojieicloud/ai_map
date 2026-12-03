# AnalysisApplicationDocumentChanged Event

| AnalysisApplicationDocumentChanged Event | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Occurs when the[Document](P_Spotfire_Dxp_Application_AnalysisApplication_Document.md)property has changed. That is, the document has been closed or a new document has been opened.Namespace:[Spotfire.Dxp.Application](N_Spotfire_Dxp_Application.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[AnalysisApplication Class](T_Spotfire_Dxp_Application_AnalysisApplication.md)[Spotfire.Dxp.Application Namespace](N_Spotfire_Dxp_Application.md)