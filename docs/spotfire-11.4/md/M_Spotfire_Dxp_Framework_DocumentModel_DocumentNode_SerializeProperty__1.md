# DocumentNodeSerializePropertyT Method (SerializationInfo, StreamingContext, UndoableCrossReferencePropertyT)

| DocumentNodeSerializePropertyT Method (SerializationInfo, StreamingContext, UndoableCrossReferencePropertyT) | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Serializes an Undoable*Property with value of typeTstoring it ininfowith keyproperty.Name.Namespace:[Spotfire.Dxp.Framework.DocumentModel](N_Spotfire_Dxp_Framework_DocumentModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[DocumentNode Class](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md)SerializeProperty Overload[Spotfire.Dxp.Framework.DocumentModel Namespace](N_Spotfire_Dxp_Framework_DocumentModel.md)