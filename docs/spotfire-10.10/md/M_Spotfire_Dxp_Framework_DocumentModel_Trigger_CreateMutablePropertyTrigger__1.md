# TriggerCreateMutablePropertyTriggerT Method (DocumentNode, PropertyName, PropertyName)

| TriggerCreateMutablePropertyTriggerT Method (DocumentNode, PropertyName, PropertyName) | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Creates a[Trigger](T_Spotfire_Dxp_Framework_DocumentModel_Trigger.md)that fires and dynamically re-computes a nested[Trigger](T_Spotfire_Dxp_Framework_DocumentModel_Trigger.md)when the contents of an[UndoablePropertyT](T_Spotfire_Dxp_Framework_DocumentModel_UndoableProperty_1.md)or[UndoableCrossReferencePropertyT](T_Spotfire_Dxp_Framework_DocumentModel_UndoableCrossReferenceProperty_1.md)changes.Namespace:[Spotfire.Dxp.Framework.DocumentModel](N_Spotfire_Dxp_Framework_DocumentModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public static Trigger CreateMutablePropertyTrigger<T>( DocumentNode node, PropertyName propertyName, params PropertyName[] triggeringPropertyNames ) where T : DocumentNode
```

##### Parameters
nodeType:[Spotfire.Dxp.Framework.DocumentModelDocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md)The node containing the mutable property.propertyNameType:[Spotfire.Dxp.Framework.DocumentModelPropertyName](T_Spotfire_Dxp_Framework_DocumentModel_PropertyName.md)PropertyName of the mutable property. This must be an 

              UndoableProperty or an UndoableCrossReferenceProperty owned by the specifiednode.triggeringPropertyNamesType:[Spotfire.Dxp.Framework.DocumentModelPropertyName](T_Spotfire_Dxp_Framework_DocumentModel_PropertyName.md)The PropertyNames of the properties in the node referenced by the

              specifiednodeandpropertyNamethat shall fire the 

              MutablePropertyTrigger.
##### Type Parameters
TThe type of the referenced node.
##### Return Value
Type:[Trigger](T_Spotfire_Dxp_Framework_DocumentModel_Trigger.md)
## Remarks

---
This method is a convenience method for:
```csharp
CreateMutablePropertyTrigger<T>(node, propertyName, delegate(T referencedNode) { return Trigger.CreatePropertyTrigger(referencedNode, triggeringPropertyNames); });
```

## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Trigger Class](T_Spotfire_Dxp_Framework_DocumentModel_Trigger.md)CreateMutablePropertyTrigger Overload[Spotfire.Dxp.Framework.DocumentModel Namespace](N_Spotfire_Dxp_Framework_DocumentModel.md)