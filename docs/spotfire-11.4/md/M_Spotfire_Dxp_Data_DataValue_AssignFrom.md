# DataValueAssignFrom Method

| DataValueAssignFrom Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Sets this DataValue instance equal to another DataValue instance.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[DataValue Class](T_Spotfire_Dxp_Data_DataValue.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)