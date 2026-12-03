# ViewRegistryCreateViewT Method (Object, Type)

| ViewRegistryCreateViewT Method (Object, Type) | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Creates and binds a view object of typeTto the specifiedmodelobject. The specifiedmodelTypeis used

            to determine the type of the specifiedmodelobject when the view

            type is looked up.Namespace:[Spotfire.Dxp.Framework.ApplicationModel](N_Spotfire_Dxp_Framework_ApplicationModel.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public T CreateView<T>( Object model, Type modelType ) where T : class
```

##### Parameters
modelType:SystemObjectThe model object to be bound to the returned View.

            It will be supplied as the argument to the view's constructor.

            The model object must be assignable to the speficiedmodelType.modelTypeType:SystemTypeThe model object type used as key when looking up the view type.
##### Type Parameters
TThe view base or interface type to search for.

            The type to cast the returned view to.
##### Return Value
Type:TA view bound tomodel, or null if none is found or if the

            created view cannot be casted toT(it will be created anyway,

            if possible).

            The returned view's type will be assignable toT
## Exceptions

---

| Exception | Condition |
| --- | --- |
| InvalidOperationException | If the required constructor cannot be found. |
| Exception | If the view's constructor throws an Exception that exception will be re-thrown. If the view cannot be constructed for other reasons. |

## Remarks

---
The view found in the register must have a public constructor taking one

            argument of typemodelType.
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[ViewRegistry Class](T_Spotfire_Dxp_Framework_ApplicationModel_ViewRegistry.md)CreateView Overload[Spotfire.Dxp.Framework.ApplicationModel Namespace](N_Spotfire_Dxp_Framework_ApplicationModel.md)