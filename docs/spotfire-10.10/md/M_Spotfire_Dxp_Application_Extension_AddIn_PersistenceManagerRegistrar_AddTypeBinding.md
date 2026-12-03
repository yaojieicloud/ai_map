# AddInPersistenceManagerRegistrarAddTypeBinding Method

| AddInPersistenceManagerRegistrarAddTypeBinding Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Adds a binding of a type with the specified original assembly and type name. 

            Use this method to add support for backwards compatibility with respect to removed types.

            When an object with the specified specified original assembly and type, marked with a PersistenceVersion 

            attribute less than the specified majorUpperVersion and minorUpperVersion, is encountered in the 

            serialized format, an object of the specified boundType will be deserialized in place of the

            original type.Namespace:[Spotfire.Dxp.Application.Extension](N_Spotfire_Dxp_Application_Extension.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public void AddTypeBinding( string originalAssemblyName, string originalTypeName, int majorUpperVersion, int minorUpperVersion, Type boundType )
```

##### Parameters
originalAssemblyNameType:SystemStringName of the original assembly.originalTypeNameType:SystemStringName of the original type.majorUpperVersionType:SystemInt32Used with minorVersion to specify when this binding shall apply.minorUpperVersionType:SystemInt32The smallest minor version (within the specified majorVersion) 

            of the specified original type for which  

            this binding shall not apply.boundTypeType:SystemTypeThe type that is to be bound to the specified original type.
## Examples

---
Assume that type A is no longer available and has been replaced by type B. Also assume that the last 

            PersistenceVersion of A was 1.7. To deserialize a 

            document containing objects of type A as objects of type B, a call to 

            PersistenceManager.AddTypeBinding() must be made. 

            Typically, the call shall be made by an AddIn related to A and B.
```csharp
persistenceManager.AddTypeBinding( "The.Assembly.Name.Of.Type.A, Version=1.0.0.0, PublicKeyToken=094358714857...", "Some.Namespace.A", 1, 8, typeof(B));
```
With the binding above, all occurences of type A in the serialized document will be replaced 

            with type B, including uses as array element type and generic arguments. Thus a serialized List<A>

            will deserialize as a List<B>.
It is also possible to add bindings for generic types. Assume that the type Foo<T> is no longer available and has been replaced by type Bar<T>. Also assume that the last PersistenceVersion of Foo<T> was 1.0. To deserialize a document containing objects of type Foo<int>, Foo<string>, etc., as objects of type Bar<int> and Bar<string>, a call to PersistenceManager.AddTypeBinding() must be made as follows: CopypersistenceManager.AddTypeBinding( "The.Assembly.Name.Of.Type.Foo, Version=1.0.0.0, PublicKeyToken=094358714857...", "Some.Namespace.Foo`1", // The "`1" syntax means "Generic type with one type argument". 1, 1, typeof(Bar<>));AddLanguageTabSet("ID0EAAAABA");

## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[AddInPersistenceManagerRegistrar Class](T_Spotfire_Dxp_Application_Extension_AddIn_PersistenceManagerRegistrar.md)[Spotfire.Dxp.Application.Extension Namespace](N_Spotfire_Dxp_Application_Extension.md)