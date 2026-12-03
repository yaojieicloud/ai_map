# DataCacheTKey, TValueTryGetValue Method

| DataCacheTKey, TValueTryGetValue Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Tries to get a value for a certain key.Namespace:[Spotfire.Dxp.Data.Collections](N_Spotfire_Dxp_Data_Collections.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
[FriendVisibleAttribute(true)] public bool TryGetValue( TKey key, out TValue value )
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[DataCacheTKey, TValue Class](T_Spotfire_Dxp_Data_Collections_DataCache_2.md)[Spotfire.Dxp.Data.Collections Namespace](N_Spotfire_Dxp_Data_Collections.md)