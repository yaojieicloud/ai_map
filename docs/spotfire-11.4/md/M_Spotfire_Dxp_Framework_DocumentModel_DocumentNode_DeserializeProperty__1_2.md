# DocumentNodeDeserializePropertyT Method (SerializationInfo, StreamingContext, PropertyName, UndoablePropertyT)

| DocumentNodeDeserializePropertyT Method (SerializationInfo, StreamingContext, PropertyName, UndoablePropertyT) | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Deserializes an[UndoablePropertyT](T_Spotfire_Dxp_Framework_DocumentModel_UndoableProperty_1.md)with value of typeTstored ininfowith keypropertyName.Namespace:[Spotfire.Dxp.Framework.DocumentModel](N_Spotfire_Dxp_Framework_DocumentModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
protected void DeserializeProperty<T>( SerializationInfo info, StreamingContext context, PropertyName propertyName, out UndoableProperty<T> field )
```

##### Parameters
infoType:System.Runtime.SerializationSerializationInfoThe SerializationInfo for the document node that owns the property.contextType:System.Runtime.SerializationStreamingContextThe context.propertyNameType:[Spotfire.Dxp.Framework.DocumentModelPropertyName](T_Spotfire_Dxp_Framework_DocumentModel_PropertyName.md)Name of the property.fieldType:[Spotfire.Dxp.Framework.DocumentModelUndoableProperty](T_Spotfire_Dxp_Framework_DocumentModel_UndoableProperty_1.md)TThe field that the[UndoablePropertyT](T_Spotfire_Dxp_Framework_DocumentModel_UndoableProperty_1.md)will be assigned to. This shall be areadonlyfield.
##### Type Parameters
T
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[DocumentNode Class](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md)DeserializeProperty Overload[Spotfire.Dxp.Framework.DocumentModel Namespace](N_Spotfire_Dxp_Framework_DocumentModel.md)