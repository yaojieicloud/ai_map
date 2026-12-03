# DocumentViewForEach Method

| DocumentViewForEach Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Executes the specified action for each view of the document.Namespace:[Spotfire.Dxp.Framework.DocumentModel](N_Spotfire_Dxp_Framework_DocumentModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[DocumentView Class](T_Spotfire_Dxp_Framework_DocumentModel_DocumentView.md)[Spotfire.Dxp.Framework.DocumentModel Namespace](N_Spotfire_Dxp_Framework_DocumentModel.md)