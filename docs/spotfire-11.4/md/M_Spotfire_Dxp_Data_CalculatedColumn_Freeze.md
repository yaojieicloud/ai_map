# CalculatedColumnFreeze Method

| CalculatedColumnFreeze Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Freezes this CalculatedColumn column. After this operation

            is performed it is not possible anymore to use this class instance.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public void Freeze()
```

## Exceptions

---

| Exception | Condition |
| --- | --- |
| InvalidOperationException | Thrown if the column is not a calculated column anymore. |

## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[CalculatedColumn Class](T_Spotfire_Dxp_Data_CalculatedColumn.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)