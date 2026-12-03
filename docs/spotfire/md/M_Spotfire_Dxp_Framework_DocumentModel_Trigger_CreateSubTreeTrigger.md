# TriggerCreateSubTreeTrigger Method

| TriggerCreateSubTreeTrigger Method | Spotfire 15.1 API Reference |
| --- | --- |
Creates a[Trigger](T_Spotfire_Dxp_Framework_DocumentModel_Trigger.md)that fires when certain changes in a sub-tree are made.Namespace:[Spotfire.Dxp.Framework.DocumentModel](N_Spotfire_Dxp_Framework_DocumentModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public static Trigger CreateSubTreeTrigger( DocumentNode node, Type nodeType, params PropertyName[] propertyNames )
```

##### Parameters
nodeType:[Spotfire.Dxp.Framework.DocumentModelDocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md)The root of the sub tree that has properties that shall cause this trigger to fire.nodeTypeType:SystemTypeThe type of the nodes in the specified sub tree that has properties that shall 

            cause this trigger to fire.propertyNamesType:[Spotfire.Dxp.Framework.DocumentModelPropertyName](T_Spotfire_Dxp_Framework_DocumentModel_PropertyName.md)The PropertyNames of the properties on nodes of the specifiednodeTypethat the trigger shall monitor for changes. When one of these properties are changed the trigger fires.
##### Return Value
Type:[Trigger](T_Spotfire_Dxp_Framework_DocumentModel_Trigger.md)
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Trigger Class](T_Spotfire_Dxp_Framework_DocumentModel_Trigger.md)[Spotfire.Dxp.Framework.DocumentModel Namespace](N_Spotfire_Dxp_Framework_DocumentModel.md)