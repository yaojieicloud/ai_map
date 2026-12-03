# ClosingEventArgsTAddCloseAction Method

| ClosingEventArgsTAddCloseAction Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Adds a delegate for actions to take when closing the Document. This

            shall typically dispose external event handlers.Namespace:[Spotfire.Dxp.Framework.DocumentModel](N_Spotfire_Dxp_Framework_DocumentModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public void AddCloseAction( ClosingEventArgsTCloseAction closeAction )
```

##### Parameters
closeActionType:[Spotfire.Dxp.Framework.DocumentModelClosingEventArgsTCloseAction](T_Spotfire_Dxp_Framework_DocumentModel_ClosingEventArgs_1_CloseAction.md)A delegate that shall be called before 

            the document is closed. If the close is canceled, this delegate

            will not be called.
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[ClosingEventArgsT Class](T_Spotfire_Dxp_Framework_DocumentModel_ClosingEventArgs_1.md)[Spotfire.Dxp.Framework.DocumentModel Namespace](N_Spotfire_Dxp_Framework_DocumentModel.md)