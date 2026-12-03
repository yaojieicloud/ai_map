# DocumentNodeDeserializePropertyT Method (SerializationInfo, StreamingContext, PropertyName, UndoableCrossReferencePropertyT)

| DocumentNodeDeserializePropertyT Method (SerializationInfo, StreamingContext, PropertyName, UndoableCrossReferencePropertyT) | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Deserializes an[UndoableCrossReferencePropertyT](T_Spotfire_Dxp_Framework_DocumentModel_UndoableCrossReferenceProperty_1.md)with value of typeTstored ininfowith keypropertyName.Namespace:[Spotfire.Dxp.Framework.DocumentModel](N_Spotfire_Dxp_Framework_DocumentModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[DocumentNode Class](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md)DeserializeProperty Overload[Spotfire.Dxp.Framework.DocumentModel Namespace](N_Spotfire_Dxp_Framework_DocumentModel.md)