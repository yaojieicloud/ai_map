# DataCacheTKey, TValueSet Method

| DataCacheTKey, TValueSet Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Sets a value for a certain key. If the key already exists in this cache the corresponding value is replaced.Namespace:[Spotfire.Dxp.Data.Collections](N_Spotfire_Dxp_Data_Collections.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[DataCacheTKey, TValue Class](T_Spotfire_Dxp_Data_Collections_DataCache_2.md)[Spotfire.Dxp.Data.Collections Namespace](N_Spotfire_Dxp_Data_Collections.md)