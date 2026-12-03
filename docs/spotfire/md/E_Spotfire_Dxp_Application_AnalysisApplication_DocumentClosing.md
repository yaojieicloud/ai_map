# AnalysisApplicationDocumentClosing Event

| AnalysisApplicationDocumentClosing Event | Spotfire 15.1 API Reference |
| --- | --- |
Occurs when the[Document](P_Spotfire_Dxp_Application_AnalysisApplication_Document.md)is closing. All components 

            that listen to events from the document must also listen to this event with handlers that 

            only adds close actions using[AddCloseAction(ClosingEventArgsTCloseAction)](M_Spotfire_Dxp_Framework_DocumentModel_ClosingEventArgs_1_AddCloseAction.md).

            The typical responsibility of a close action is to tear down views of the document, which includes 

            disposing[ExternalEventManager](T_Spotfire_Dxp_Framework_DocumentModel_ExternalEventManager.md)s.Namespace:[Spotfire.Dxp.Application](N_Spotfire_Dxp_Application.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[AnalysisApplication Class](T_Spotfire_Dxp_Application_AnalysisApplication.md)[Spotfire.Dxp.Application Namespace](N_Spotfire_Dxp_Application.md)