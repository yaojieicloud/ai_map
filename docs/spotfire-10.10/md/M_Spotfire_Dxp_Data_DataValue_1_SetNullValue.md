# DataValueTSetNullValue Method

| DataValueTSetNullValue Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Makes this DataValue instance represents a null value. That is, an invalid value with a null

            data error. After the method call, HasValidValue will return false, IsNullValue will return true,

            and HasDataError will return false. The ValidValue property will be null.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public override void SetNullValue()
```

## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[DataValueT Class](T_Spotfire_Dxp_Data_DataValue_1.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)