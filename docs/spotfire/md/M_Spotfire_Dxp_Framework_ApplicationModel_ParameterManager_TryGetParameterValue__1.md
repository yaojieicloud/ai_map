# ParameterManagerTryGetParameterValueT Method

| ParameterManagerTryGetParameterValueT Method | Spotfire 15.1 API Reference |
| --- | --- |
Gets the value assigned to the parameter identified by the givenparameterName.Namespace:[Spotfire.Dxp.Framework.ApplicationModel](N_Spotfire_Dxp_Framework_ApplicationModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public abstract bool TryGetParameterValue<T>( string parameterName, out T value )
```

##### Parameters
parameterNameType:SystemStringThe parameter name.valueType:TThe parameter value.
##### Type Parameters
TThe type of the parameter value. The supported types are:string,int,long,decimal,float,double,DateTime,TimeSpanandboolor a generic list (IList`1) of any of these types.
##### Return Value
Type:Booleantrueif the parameter exists and has a value that can be converted to the type given byT;

            otherwise,false.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[ParameterManager Class](T_Spotfire_Dxp_Framework_ApplicationModel_ParameterManager.md)[Spotfire.Dxp.Framework.ApplicationModel Namespace](N_Spotfire_Dxp_Framework_ApplicationModel.md)