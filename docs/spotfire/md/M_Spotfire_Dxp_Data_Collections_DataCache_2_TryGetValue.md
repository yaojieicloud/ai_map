# DataCacheTKey, TValueTryGetValue Method

| DataCacheTKey, TValueTryGetValue Method | Spotfire 15.1 API Reference |
| --- | --- |
Tries to get a value for a certain key.Namespace:[Spotfire.Dxp.Data.Collections](N_Spotfire_Dxp_Data_Collections.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public bool TryGetValue( TKey key, out TValue value )
```

##### Parameters
keyType:[TKey](T_Spotfire_Dxp_Data_Collections_DataCache_2.md)The key of the value to get.valueType:[TValue](T_Spotfire_Dxp_Data_Collections_DataCache_2.md)When this method returns, contains the value associated with the specified key, 

            if the key is found; otherwise, the default value for the type of the value parameter
##### Return Value
Type:Booleantrueif the corresponding value was returned.
## Remarks

---
Note that having added an item to the cache before calling this method

            does not ensure that the item actually is returned in a subsequent call.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[DataCacheTKey, TValue Class](T_Spotfire_Dxp_Data_Collections_DataCache_2.md)[Spotfire.Dxp.Data.Collections Namespace](N_Spotfire_Dxp_Data_Collections.md)