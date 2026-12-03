# DocumentNodeSerializePropertyTKey, TValue Method (SerializationInfo, StreamingContext, UndoableDictionaryTKey, TValue)

| DocumentNodeSerializePropertyTKey, TValue Method (SerializationInfo, StreamingContext, UndoableDictionaryTKey, TValue) | Spotfire 15.1 API Reference |
| --- | --- |
Serializes an UndoableDictionary storing it ininfowith key given by the property name of thedictionary.Namespace:[Spotfire.Dxp.Framework.DocumentModel](N_Spotfire_Dxp_Framework_DocumentModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
protected void SerializeProperty<TKey, TValue>( SerializationInfo info, StreamingContext context, UndoableDictionary<TKey, TValue> dictionary )
```

##### Parameters
infoType:System.Runtime.SerializationSerializationInfoThe SerializationInfo for the document node that owns the property.contextType:System.Runtime.SerializationStreamingContextThe context.dictionaryType:[Spotfire.Dxp.Framework.DocumentModelUndoableDictionary](T_Spotfire_Dxp_Framework_DocumentModel_UndoableDictionary_2.md)TKey,TValueThe dictionary to Serialize.
##### Type Parameters
TKeyTValue
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[DocumentNode Class](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md)SerializeProperty Overload[Spotfire.Dxp.Framework.DocumentModel Namespace](N_Spotfire_Dxp_Framework_DocumentModel.md)