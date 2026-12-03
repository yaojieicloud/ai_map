# TriggerCreateSubTreeTrigger Method

| TriggerCreateSubTreeTrigger Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Creates a[Trigger](T_Spotfire_Dxp_Framework_DocumentModel_Trigger.md)that fires when certain changes in a sub-tree are made.Namespace:[Spotfire.Dxp.Framework.DocumentModel](N_Spotfire_Dxp_Framework_DocumentModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Trigger Class](T_Spotfire_Dxp_Framework_DocumentModel_Trigger.md)[Spotfire.Dxp.Framework.DocumentModel Namespace](N_Spotfire_Dxp_Framework_DocumentModel.md)