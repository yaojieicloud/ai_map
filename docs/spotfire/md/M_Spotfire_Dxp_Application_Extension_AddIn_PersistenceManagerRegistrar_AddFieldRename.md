# AddInPersistenceManagerRegistrarAddFieldRename Method

| AddInPersistenceManagerRegistrarAddFieldRename Method | Spotfire 15.1 API Reference |
| --- | --- |
Adds a binding for the field with the specifiedoriginalFieldNamein a class of the specifiedoriginalAssemblyNameandoriginalTypeNameof a PersistenceVersion less than the specifiedmajorUpperVersionandminorUpperVersion.

            If the class or struct containing theoriginalFieldNameis being deserialized as the

            specifiedboundType, value of the field is deserialized and bound to the

            specifiednewFieldName.Namespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public void AddFieldRename( string originalAssemblyName, string originalTypeName, int majorUpperVersion, int minorUpperVersion, Type boundType, string originalFieldName, string newFieldName )
```

##### Parameters
originalAssemblyNameType:SystemStringName of the assembly of the serialized class.originalTypeNameType:SystemStringName of the type of the serialized class.majorUpperVersionType:SystemInt32The upper exclusive bound of the major version of the serialized class.minorUpperVersionType:SystemInt32The upper exclusive bound of the minor version of the serialized class.boundTypeType:SystemTypeThe Type of the class or struct being deserialized required for the 

            field rename to be made.originalFieldNameType:SystemStringName of the field in the serialized class.newFieldNameType:SystemStringThe name of the field as expected by the deserialization code of the specified boundType.
## Remarks

---
Use this class to add support for backwards compatibility with respect to name changes of

            fields in a class or struct.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[AddInPersistenceManagerRegistrar Class](T_Spotfire_Dxp_Application_Extension_AddIn_PersistenceManagerRegistrar.md)[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)