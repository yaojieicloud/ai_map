# DocumentNodeDictionaryTKey, TValueCopyTo Method

| DocumentNodeDictionaryTKey, TValueCopyTo Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Copies the elements of theICollectionTto anArray, starting at a particularArrayindex.Namespace:[Spotfire.Dxp.Framework.DocumentModel](N_Spotfire_Dxp_Framework_DocumentModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[DocumentNodeDictionaryTKey, TValue Class](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNodeDictionary_2.md)[Spotfire.Dxp.Framework.DocumentModel Namespace](N_Spotfire_Dxp_Framework_DocumentModel.md)