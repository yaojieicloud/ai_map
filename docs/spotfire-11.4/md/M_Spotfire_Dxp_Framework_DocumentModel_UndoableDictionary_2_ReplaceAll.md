# UndoableDictionaryTKey, TValueReplaceAll Method

| UndoableDictionaryTKey, TValueReplaceAll Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Replaces the contents of this instance with the elements in the

            specifiedcollection.Namespace:[Spotfire.Dxp.Framework.DocumentModel](N_Spotfire_Dxp_Framework_DocumentModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public void ReplaceAll( IEnumerable<KeyValuePair<TKey, TValue>> collection )
```

##### Parameters
collectionType:System.Collections.GenericIEnumerableKeyValuePair[TKey](T_Spotfire_Dxp_Framework_DocumentModel_UndoableDictionary_2.md),[TValue](T_Spotfire_Dxp_Framework_DocumentModel_UndoableDictionary_2.md)The collection. 

            The collection itself cannot benullor contain any elements whose keys arenull.
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[UndoableDictionaryTKey, TValue Class](T_Spotfire_Dxp_Framework_DocumentModel_UndoableDictionary_2.md)[Spotfire.Dxp.Framework.DocumentModel Namespace](N_Spotfire_Dxp_Framework_DocumentModel.md)