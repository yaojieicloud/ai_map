# DataCacheTKey, TValueSet Method

| DataCacheTKey, TValueSet Method | Spotfire 15.1 API Reference |
| --- | --- |
Sets a value for a certain key. If the key already exists in this cache the corresponding value is replaced.Namespace:[Spotfire.Dxp.Data.Collections](N_Spotfire_Dxp_Data_Collections.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public void Set( TKey key, TValue value )
```

##### Parameters
keyType:[TKey](T_Spotfire_Dxp_Data_Collections_DataCache_2.md)The key of the element to set.valueType:[TValue](T_Spotfire_Dxp_Data_Collections_DataCache_2.md)The value of the element to set. The value can benullfor reference types.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[DataCacheTKey, TValue Class](T_Spotfire_Dxp_Data_Collections_DataCache_2.md)[Spotfire.Dxp.Data.Collections Namespace](N_Spotfire_Dxp_Data_Collections.md)