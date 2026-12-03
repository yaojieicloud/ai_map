# DocumentNodeSerializePropertyT Method (SerializationInfo, StreamingContext, UndoableCrossReferencePropertyT)

| DocumentNodeSerializePropertyT Method (SerializationInfo, StreamingContext, UndoableCrossReferencePropertyT) | Spotfire 15.1 API Reference |
| --- | --- |
Serializes an Undoable*Property with value of typeTstoring it ininfowith keyproperty.Name.Namespace:[Spotfire.Dxp.Framework.DocumentModel](N_Spotfire_Dxp_Framework_DocumentModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
protected void SerializeProperty<T>( SerializationInfo info, StreamingContext context, UndoableCrossReferenceProperty<T> property ) where T : DocumentNode
```

##### Parameters
infoType:System.Runtime.SerializationSerializationInfoThe SerializationInfo for the document node that owns the property.contextType:System.Runtime.SerializationStreamingContextThe context.propertyType:[Spotfire.Dxp.Framework.DocumentModelUndoableCrossReferenceProperty](T_Spotfire_Dxp_Framework_DocumentModel_UndoableCrossReferenceProperty_1.md)TThe property to Serialize.
##### Type Parameters
T
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[DocumentNode Class](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md)SerializeProperty Overload[Spotfire.Dxp.Framework.DocumentModel Namespace](N_Spotfire_Dxp_Framework_DocumentModel.md)