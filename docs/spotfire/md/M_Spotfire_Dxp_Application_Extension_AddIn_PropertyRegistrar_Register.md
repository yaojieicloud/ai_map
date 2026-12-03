# AddInPropertyRegistrarRegister Method

| AddInPropertyRegistrarRegister Method | Spotfire 15.1 API Reference |
| --- | --- |
Register a new property, this will be added as a[DataProperty](T_Spotfire_Dxp_Data_DataProperty.md)in the[DataPropertyRegistry](T_Spotfire_Dxp_Data_DataPropertyRegistry.md).Namespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public void Register( CustomTypeIdentifier typeId, DataPropertyClass propertyClass, Object defaultValue, DataType valueType, DataPropertyAttributes attributes )
```

##### Parameters
typeIdType:[Spotfire.Dxp.Application.ExtensionCustomTypeIdentifier](T_Spotfire_Dxp_Application_Extension_CustomTypeIdentifier.md)The data property type identifier.propertyClassType:[Spotfire.Dxp.DataDataPropertyClass](T_Spotfire_Dxp_Data_DataPropertyClass.md)The property class, if this should be a table, analysis or column property.defaultValueType:SystemObjectThe default value for the property, may be null.valueTypeType:[Spotfire.Dxp.DataDataType](T_Spotfire_Dxp_Data_DataType.md)The data type of the property value.attributesType:[Spotfire.Dxp.DataDataPropertyAttributes](T_Spotfire_Dxp_Data_DataPropertyAttributes.md)The attributes for property.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[AddInPropertyRegistrar Class](T_Spotfire_Dxp_Application_Extension_AddIn_PropertyRegistrar.md)[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)