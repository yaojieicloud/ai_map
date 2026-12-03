# DocumentNodeDictionaryTKey, TValueCopyTo Method

| DocumentNodeDictionaryTKey, TValueCopyTo Method | Spotfire 15.1 API Reference |
| --- | --- |
Copies the elements of theICollectionTto anArray, starting at a particularArrayindex.Namespace:[Spotfire.Dxp.Framework.DocumentModel](N_Spotfire_Dxp_Framework_DocumentModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
| ArgumentNullException | arrayis. |
| ArgumentOutOfRangeException | arrayIndexis less than 0. |
| ArgumentException | The number of elements in the sourceICollectionTis greater than the available space fromarrayIndexto the end of the destinationarray. |

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[DocumentNodeDictionaryTKey, TValue Class](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeDictionary_2.md)[Spotfire.Dxp.Framework.DocumentModel Namespace](N_Spotfire_Dxp_Framework_DocumentModel.md)