# AddInPersistenceManagerRegistrarAddFieldRename Method

| AddInPersistenceManagerRegistrarAddFieldRename Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Adds a binding for the field with the specifiedoriginalFieldNamein a class of the specifiedoriginalAssemblyNameandoriginalTypeNameof a PersistenceVersion less than the specifiedmajorUpperVersionandminorUpperVersion.

            If the class or struct containing theoriginalFieldNameis being deserialized as the

            specifiedboundType, value of the field is deserialized and bound to the

            specifiednewFieldName.Namespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[AddInPersistenceManagerRegistrar Class](T_Spotfire_Dxp_Application_Extension_AddIn_PersistenceManagerRegistrar.md)[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)