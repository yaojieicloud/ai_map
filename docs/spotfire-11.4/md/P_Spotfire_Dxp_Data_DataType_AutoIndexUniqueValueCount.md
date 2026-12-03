# DataTypeAutoIndexUniqueValueCount Property

| DataTypeAutoIndexUniqueValueCount Property | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Gets the unique value count threshold value for auto-indexing. An imported column with a

            unique value count less or equal to this threshold will always be indexed.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public int AutoIndexUniqueValueCount { get; }
```

##### Property Value
Type:Int32
## Remarks

---
A value of -1 means that the column is always auto-indexed.
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[DataType Class](T_Spotfire_Dxp_Data_DataType.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)