# DataValueAssignFrom Method

| DataValueAssignFrom Method | Spotfire 15.1 API Reference |
| --- | --- |
Sets this DataValue instance equal to another DataValue instance.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public abstract void AssignFrom( DataValue other )
```

##### Parameters
otherType:[Spotfire.Dxp.DataDataValue](T_Spotfire_Dxp_Data_DataValue.md)The other DataValue.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentException | If the argument is not of a matching subtype. |
| ArgumentNullException | If the argument is null. |

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[DataValue Class](T_Spotfire_Dxp_Data_DataValue.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)