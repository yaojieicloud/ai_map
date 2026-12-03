# ClosingEventArgsTAddCloseAction Method

| ClosingEventArgsTAddCloseAction Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Adds a delegate for actions to take when closing the Document. This

            shall typically dispose external event handlers.Namespace:[Spotfire.Dxp.Framework.DocumentModel](N_Spotfire_Dxp_Framework_DocumentModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[ClosingEventArgsT Class](T_Spotfire_Dxp_Framework_DocumentModel_ClosingEventArgs_1.md)[Spotfire.Dxp.Framework.DocumentModel Namespace](N_Spotfire_Dxp_Framework_DocumentModel.md)