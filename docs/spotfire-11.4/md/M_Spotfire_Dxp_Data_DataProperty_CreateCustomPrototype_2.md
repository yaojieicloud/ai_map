# DataPropertyCreateCustomPrototype Method (String, String, Object, DataType, DataPropertyAttributes)

| DataPropertyCreateCustomPrototype Method (String, String, Object, DataType, DataPropertyAttributes) | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Creates a prototype for a custom data property.Namespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public static DataProperty CreateCustomPrototype( string propertyName, string description, Object defaultValue, DataType dataType, DataPropertyAttributes attributes )
```

##### Parameters
propertyNameType:SystemStringThe property name, must be a qualified name.descriptionType:SystemStringThe description of the property.defaultValueType:SystemObjectThe default value.dataTypeType:[Spotfire.Dxp.DataDataType](T_Spotfire_Dxp_Data_DataType.md)The value type.attributesType:[Spotfire.Dxp.DataDataPropertyAttributes](T_Spotfire_Dxp_Data_DataPropertyAttributes.md)The property attributes.
##### Return Value
Type:[DataProperty](T_Spotfire_Dxp_Data_DataProperty.md)A data property prototype.
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[DataProperty Class](T_Spotfire_Dxp_Data_DataProperty.md)CreateCustomPrototype Overload[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)