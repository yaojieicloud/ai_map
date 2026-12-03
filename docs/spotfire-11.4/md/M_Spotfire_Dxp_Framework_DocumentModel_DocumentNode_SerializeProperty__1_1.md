# DocumentNodeSerializePropertyT Method (SerializationInfo, StreamingContext, UndoableListT)

| DocumentNodeSerializePropertyT Method (SerializationInfo, StreamingContext, UndoableListT) | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Serializes an UndoableList with values of typeTstoring it ininfowith keylist.Name.Namespace:[Spotfire.Dxp.Framework.DocumentModel](N_Spotfire_Dxp_Framework_DocumentModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
protected void SerializeProperty<T>( SerializationInfo info, StreamingContext context, UndoableList<T> list )
```

##### Parameters
infoType:System.Runtime.SerializationSerializationInfoThe SerializationInfo for the document node that owns the property.contextType:System.Runtime.SerializationStreamingContextThe context.listType:[Spotfire.Dxp.Framework.DocumentModelUndoableList](T_Spotfire_Dxp_Framework_DocumentModel_UndoableList_1.md)TThe list to Serialize.
##### Type Parameters
T
## Remarks

---
This method will perform the serialization differently depending on thecontext. 

            List objects must be serialized in undo operations but should not be serialized

            when the document is saved.
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[DocumentNode Class](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md)SerializeProperty Overload[Spotfire.Dxp.Framework.DocumentModel Namespace](N_Spotfire_Dxp_Framework_DocumentModel.md)