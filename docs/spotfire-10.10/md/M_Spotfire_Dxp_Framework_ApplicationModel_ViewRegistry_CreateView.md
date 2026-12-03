# ViewRegistryCreateView Method (Type, Object)

| ViewRegistryCreateView Method (Type, Object) | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Creates and binds a view object of the specifiedviewBaseTypetype to the specifiedmodelobject.Namespace:[Spotfire.Dxp.Framework.ApplicationModel](N_Spotfire_Dxp_Framework_ApplicationModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public Object CreateView( Type viewBaseType, Object model )
```

##### Parameters
viewBaseTypeType:SystemTypeThe view type to search for.

            The returned view's type will be assignable to this type.modelType:SystemObjectThe model object to be bound to the returned view. 

            Its type will be used when searching for the view.

            It will be supplied as the argument to the view's constructor.
##### Return Value
Type:ObjectA view bound tomodel, or null if none is found.

            The returned view's type will be assignable toviewBaseType
## Exceptions

---

| Exception | Condition |
| --- | --- |
| InvalidOperationException | If the required constructor cannot be found. If the view cannot be constructed for other reasons. |
| Exception | If the view's constructor throws an Exception that exception will be re-thrown. |

## Remarks

---
The View found in the register must have a public constructor taking one 

            argument ofmodeltype.
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[ViewRegistry Class](T_Spotfire_Dxp_Framework_ApplicationModel_ViewRegistry.md)CreateView Overload[Spotfire.Dxp.Framework.ApplicationModel Namespace](N_Spotfire_Dxp_Framework_ApplicationModel.md)