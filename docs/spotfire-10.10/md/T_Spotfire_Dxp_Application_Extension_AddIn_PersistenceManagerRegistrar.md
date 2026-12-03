# AddInPersistenceManagerRegistrar Class

| AddInPersistenceManagerRegistrar Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
This class is used when overriding[RegisterTypeBindings(AddInPersistenceManagerRegistrar)](M_Spotfire_Dxp_Application_Extension_AddIn_RegisterTypeBindings.md)method to

            register type bindings for the deserialization engine.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Application.ExtensionAddInPersistenceManagerRegistrarNamespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public class PersistenceManagerRegistrar
```

The AddInPersistenceManagerRegistrar type exposes the following members.

## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [AddAssemblyBinding](M_Spotfire_Dxp_Application_Extension_AddIn_PersistenceManagerRegistrar_AddAssemblyBinding.md) | Adds a binding of an entire assembly. |
|   | [AddFieldRename](M_Spotfire_Dxp_Application_Extension_AddIn_PersistenceManagerRegistrar_AddFieldRename.md) | Adds a binding for the field with the specified originalFieldName in a class of the specified originalAssemblyName and originalTypeName of a PersistenceVersion less than the specified majorUpperVersion and minorUpperVersion. If the class or struct containing the originalFieldName is being deserialized as the specified boundType, value of the field is deserialized and bound to the specified newFieldName. |
|   | [AddFieldTypeBinding](M_Spotfire_Dxp_Application_Extension_AddIn_PersistenceManagerRegistrar_AddFieldTypeBinding.md) | Adds a binding for the specified fieldName in the class or struct specified by definingType. The value of such fields are deserialized as the specified fieldType. |
|   | [AddNamespaceRename](M_Spotfire_Dxp_Application_Extension_AddIn_PersistenceManagerRegistrar_AddNamespaceRename.md) | Adds a binding for a namespace rename. |
|   | [AddTypeBinding](M_Spotfire_Dxp_Application_Extension_AddIn_PersistenceManagerRegistrar_AddTypeBinding.md) | Adds a binding of a type with the specified original assembly and type name. Use this method to add support for backwards compatibility with respect to removed types. When an object with the specified specified original assembly and type, marked with a PersistenceVersion attribute less than the specified majorUpperVersion and minorUpperVersion, is encountered in the serialized format, an object of the specified boundType will be deserialized in place of the original type. |
|   | Equals | Determines whether the specified Object is equal to the current Object.(Inherited fromObject.) |
|   | Finalize | Allows an object to try to free resources and perform other cleanup operations before it is reclaimed by garbage collection.(Inherited fromObject.) |
|   | GetHashCode | Serves as a hash function for a particular type.(Inherited fromObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | MemberwiseClone | Creates a shallow copy of the current Object.(Inherited fromObject.) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)