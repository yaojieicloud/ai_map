# DocumentNodeDictionaryTKey, TValueCopyTo Method

| DocumentNodeDictionaryTKey, TValueCopyTo Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Copies the elements of theICollectionTto anArray, starting at a particularArrayindex.Namespace:[Spotfire.Dxp.Framework.DocumentModel](N_Spotfire_Dxp_Framework_DocumentModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public void CopyTo( KeyValuePair<TKey, TValue>[] array, int arrayIndex )
```

##### Parameters
arrayType:System.Collections.GenericKeyValuePair[TKey](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeDictionary_2.md),[TValue](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeDictionary_2.md)The one-dimensionalArraythat is the destination of the elements copied fromICollectionT. TheArraymust have zero-based indexing.arrayIndexType:SystemInt32The zero-based index in array at which copying begins.
##### Implements
ICollectionTCopyTo(T, Int32)
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentNullException | arrayis null. |
| ArgumentOutOfRangeException | arrayIndexis less than 0. |
| ArgumentException | The number of elements in the sourceICollectionTis greater than the available space fromarrayIndexto the end of the destinationarray. |

## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[DocumentNodeDictionaryTKey, TValue Class](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeDictionary_2.md)[Spotfire.Dxp.Framework.DocumentModel Namespace](N_Spotfire_Dxp_Framework_DocumentModel.md)