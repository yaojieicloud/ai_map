# DocumentNodeDeserializePropertyT Method (SerializationInfo, StreamingContext, PropertyName, UndoableCrossReferencePropertyT)

| DocumentNodeDeserializePropertyT Method (SerializationInfo, StreamingContext, PropertyName, UndoableCrossReferencePropertyT) | Spotfire 15.1 API Reference |
| --- | --- |
Deserializes an[UndoableCrossReferencePropertyT](T_Spotfire_Dxp_Framework_DocumentModel_UndoableCrossReferenceProperty_1.md)with value of typeTstored ininfowith keypropertyName.Namespace:[Spotfire.Dxp.Framework.DocumentModel](N_Spotfire_Dxp_Framework_DocumentModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
protected void DeserializeProperty<T>( SerializationInfo info, StreamingContext context, PropertyName propertyName, out UndoableCrossReferenceProperty<T> field ) where T : DocumentNode
```

##### Parameters
infoType:System.Runtime.SerializationSerializationInfoThe SerializationInfo for the document node that owns the property.contextType:System.Runtime.SerializationStreamingContextThe context.propertyNameType:[Spotfire.Dxp.Framework.DocumentModelPropertyName](T_Spotfire_Dxp_Framework_DocumentModel_PropertyName.md)Name of the property.fieldType:[Spotfire.Dxp.Framework.DocumentModelUndoableCrossReferenceProperty](T_Spotfire_Dxp_Framework_DocumentModel_UndoableCrossReferenceProperty_1.md)TThe field that the[UndoableCrossReferencePropertyT](T_Spotfire_Dxp_Framework_DocumentModel_UndoableCrossReferenceProperty_1.md)will be assigned to. This shall be areadonlyfield.
##### Type Parameters
T
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[DocumentNode Class](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md)DeserializeProperty Overload[Spotfire.Dxp.Framework.DocumentModel Namespace](N_Spotfire_Dxp_Framework_DocumentModel.md)