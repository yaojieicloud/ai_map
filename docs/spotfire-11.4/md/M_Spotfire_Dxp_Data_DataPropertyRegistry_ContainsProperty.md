# DataPropertyRegistryContainsProperty Method

| DataPropertyRegistryContainsProperty Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Checks if the property named exists in the given[DataPropertyClass](T_Spotfire_Dxp_Data_DataPropertyClass.md).Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public bool ContainsProperty( DataPropertyClass propertyClass, string propertyName )
```

##### Parameters
propertyClassType:[Spotfire.Dxp.DataDataPropertyClass](T_Spotfire_Dxp_Data_DataPropertyClass.md)The property class to find the

            property in.propertyNameType:SystemStringThe name of the property to find.
##### Return Value
Type:BooleanTrue if the property exists in the property class, 

            false otherwise.
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[DataPropertyRegistry Class](T_Spotfire_Dxp_Data_DataPropertyRegistry.md)[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)