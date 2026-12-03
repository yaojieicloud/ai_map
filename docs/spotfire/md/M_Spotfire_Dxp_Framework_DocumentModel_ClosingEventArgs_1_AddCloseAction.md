# ClosingEventArgsTAddCloseAction Method

| ClosingEventArgsTAddCloseAction Method | Spotfire 15.1 API Reference |
| --- | --- |
Adds a delegate for actions to take when closing the Document. This

            shall typically dispose external event handlers.Namespace:[Spotfire.Dxp.Framework.DocumentModel](N_Spotfire_Dxp_Framework_DocumentModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[ClosingEventArgsT Class](T_Spotfire_Dxp_Framework_DocumentModel_ClosingEventArgs_1.md)[Spotfire.Dxp.Framework.DocumentModel Namespace](N_Spotfire_Dxp_Framework_DocumentModel.md)