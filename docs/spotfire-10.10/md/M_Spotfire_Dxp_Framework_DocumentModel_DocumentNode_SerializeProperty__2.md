# DocumentNodeSerializePropertyTKey, TValue Method (SerializationInfo, StreamingContext, UndoableDictionaryTKey, TValue)

| DocumentNodeSerializePropertyTKey, TValue Method (SerializationInfo, StreamingContext, UndoableDictionaryTKey, TValue) | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Serializes an UndoableDictionary storing it ininfowith key given by the property name of thedictionary.Namespace:[Spotfire.Dxp.Framework.DocumentModel](N_Spotfire_Dxp_Framework_DocumentModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[DocumentNode Class](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode.md)SerializeProperty Overload[Spotfire.Dxp.Framework.DocumentModel Namespace](N_Spotfire_Dxp_Framework_DocumentModel.md)