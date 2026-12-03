# DataValueSetNullValue Method

| DataValueSetNullValue Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Makes this DataValue instance represent a null value. That is, an invalid value with a null

            data error. After the method call, HasValidValue will return false, IsNullValue will return true,

            and HasDataError will return false. The ValidValue property will be null or default(T).Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public abstract void SetNullValue()
```

## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[DataValue Class](T_Spotfire_Dxp_Data_DataValue.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)