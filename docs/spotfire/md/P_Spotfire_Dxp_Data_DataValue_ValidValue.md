# DataValueValidValue Property

| DataValueValidValue Property | Spotfire 15.1 API Reference |
| --- | --- |
Gets or sets the runtime value contained in this DataValue instance, as a boxed value.

            The getter returns null for reference types and default(T) for value types, if the HasValidValue is false.

            After setting a valid value HasValidValue will be true, HasDataError and IsNullValue will be false,

            and DataError will return null.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public Object ValidValue { get; set; }
```

##### Property Value
Type:Object
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentNullException | If the setter is invoked with a null argument. |

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[DataValue Class](T_Spotfire_Dxp_Data_DataValue.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)