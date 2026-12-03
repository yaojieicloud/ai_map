# DataColumnPropertiesItem Property

| DataColumnPropertiesItem Property | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Gets or sets the value of a named property.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public Object this[ string name ] { get; set; }
```

##### Parameters
nameType:SystemStringThe name of the property to get or set.
##### Return Value
Type:ObjectThe value of the property.
## Remarks

---
The property has to be defined in the[DataPropertyRegistry](T_Spotfire_Dxp_Data_DataPropertyRegistry.md)and the value has to be of the

            same type as defined in the registry.
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[DataColumnProperties Class](T_Spotfire_Dxp_Data_DataColumnProperties.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)