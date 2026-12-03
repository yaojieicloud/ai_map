# DataCacheTKey, TValueTryGetValue Method

| DataCacheTKey, TValueTryGetValue Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Tries to get a value for a certain key.Namespace:[Spotfire.Dxp.Data.Collections](N_Spotfire_Dxp_Data_Collections.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[DataCacheTKey, TValue Class](T_Spotfire_Dxp_Data_Collections_DataCache_2.md)[Spotfire.Dxp.Data.Collections Namespace](N_Spotfire_Dxp_Data_Collections.md)