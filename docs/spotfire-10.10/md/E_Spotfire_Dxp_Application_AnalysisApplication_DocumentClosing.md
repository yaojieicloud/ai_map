# AnalysisApplicationDocumentClosing Event

| AnalysisApplicationDocumentClosing Event | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Occurs when the[Document](P_Spotfire_Dxp_Application_AnalysisApplication_Document.md)is closing. All components 

            that listen to events from the document must also listen to this event with handlers that 

            only adds close actions using[AddCloseAction(ClosingEventArgsTCloseAction)](M_Spotfire_Dxp_Framework_DocumentModel_ClosingEventArgs_1_AddCloseAction.md).

            The typical responsibility of a close action is to tear down views of the document, which includes 

            disposing[ExternalEventManager](T_Spotfire_Dxp_Framework_DocumentModel_ExternalEventManager.md)s.Namespace:[Spotfire.Dxp.Application](N_Spotfire_Dxp_Application.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public event EventHandler<ClosingEventArgs<Document>> DocumentClosing
```

##### Value
Type:SystemEventHandler[ClosingEventArgs](T_Spotfire_Dxp_Framework_DocumentModel_ClosingEventArgs_1.md)[Document](T_Spotfire_Dxp_Application_Document.md)
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[AnalysisApplication Class](T_Spotfire_Dxp_Application_AnalysisApplication.md)[Spotfire.Dxp.Application Namespace](N_Spotfire_Dxp_Application.md)