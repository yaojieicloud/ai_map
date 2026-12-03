# DocumentViewForEach Method

| DocumentViewForEach Method | Spotfire 15.1 API Reference |
| --- | --- |
Executes the specified action for each view of the document.Namespace:[Spotfire.Dxp.Framework.DocumentModel](N_Spotfire_Dxp_Framework_DocumentModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public static void ForEach( DocumentNode documentNode, Action action )
```

##### Parameters
documentNodeType:[Spotfire.Dxp.Framework.DocumentModelDocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md)Any document node in the document.actionType:SystemActionThe action that will be executed once in each view.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[DocumentView Class](T_Spotfire_Dxp_Framework_DocumentModel_DocumentView.md)[Spotfire.Dxp.Framework.DocumentModel Namespace](N_Spotfire_Dxp_Framework_DocumentModel.md)