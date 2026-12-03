# DocumentNodeSerializePropertyTKey, TValue Method (SerializationInfo, StreamingContext, UndoableDictionaryTKey, TValue)

| DocumentNodeSerializePropertyTKey, TValue Method (SerializationInfo, StreamingContext, UndoableDictionaryTKey, TValue) | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Serializes an UndoableDictionary storing it ininfowith key given by the property name of thedictionary.Namespace:[Spotfire.Dxp.Framework.DocumentModel](N_Spotfire_Dxp_Framework_DocumentModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[DocumentNode Class](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md)SerializeProperty Overload[Spotfire.Dxp.Framework.DocumentModel Namespace](N_Spotfire_Dxp_Framework_DocumentModel.md)