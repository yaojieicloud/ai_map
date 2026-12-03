# TriggerCreateMutablePropertyTriggerT Method (DocumentNode, PropertyName, ReferenceTriggerDeclarerT)

| TriggerCreateMutablePropertyTriggerT Method (DocumentNode, PropertyName, ReferenceTriggerDeclarerT) | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Creates a[Trigger](T_Spotfire_Dxp_Framework_DocumentModel_Trigger.md)that fires and dynamically re-computes a nested[Trigger](T_Spotfire_Dxp_Framework_DocumentModel_Trigger.md)when the contents of an[UndoablePropertyT](T_Spotfire_Dxp_Framework_DocumentModel_UndoableProperty_1.md)or[UndoableCrossReferencePropertyT](T_Spotfire_Dxp_Framework_DocumentModel_UndoableCrossReferenceProperty_1.md)changes.Namespace:[Spotfire.Dxp.Framework.DocumentModel](N_Spotfire_Dxp_Framework_DocumentModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public static Trigger CreateMutablePropertyTrigger<T>( DocumentNode node, PropertyName propertyName, ReferenceTriggerDeclarer<T> declarer )
```

##### Parameters
nodeType:[Spotfire.Dxp.Framework.DocumentModelDocumentNode](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md)The node containing the mutable property.propertyNameType:[Spotfire.Dxp.Framework.DocumentModelPropertyName](T_Spotfire_Dxp_Framework_DocumentModel_PropertyName.md)PropertyName of the mutable property. This must be an 

              UndoableProperty or an UndoableCrossReferenceProperty owned by the specifiednode.declarerType:[Spotfire.Dxp.Framework.DocumentModelReferenceTriggerDeclarer](T_Spotfire_Dxp_Framework_DocumentModel_ReferenceTriggerDeclarer_1.md)TThe delegate used to declare triggers on the node owned by or pointed to by the

              specifiednodeandpropertyName. 

              The MutablePropertyTrigger fires when one of the

              trigger returned by this delegate fires or when the property specifiednodeandpropertyNameis changed.

              This delegate is re-evaluated each time such a change occurs.
NOTE 1: The declarer delegate shall not modify the document.

NOTE 2: The declarer delegate shall not have any free variables. It must build its trigger by only refering to its argument node. Failure to follow this pattern may result in memory leaks.

##### Type Parameters
T
##### Return Value
Type:[Trigger](T_Spotfire_Dxp_Framework_DocumentModel_Trigger.md)The trigger.
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[Trigger Class](T_Spotfire_Dxp_Framework_DocumentModel_Trigger.md)CreateMutablePropertyTrigger Overload[Spotfire.Dxp.Framework.DocumentModel Namespace](N_Spotfire_Dxp_Framework_DocumentModel.md)