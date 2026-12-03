# ComWrapper Class

| ComWrapper Class | Spotfire 15.1 API Reference |
| --- | --- |
Wraps a COM object and provides support for calling late-bound methods on that object.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Application.InteropComWrapperNamespace:[Spotfire.Dxp.Application.Interop](N_Spotfire_Dxp_Application_Interop.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public class ComWrapper : IDisposable
```

The ComWrapper type exposes the following members.

## Constructors

---

|   | Name | Description |
| --- | --- | --- |
|   | [ComWrapper](M_Spotfire_Dxp_Application_Interop_ComWrapper__ctor.md) | Initializes a new instance of the ComWrapper class. |
Top
## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [Wrapped](P_Spotfire_Dxp_Application_Interop_ComWrapper_Wrapped.md) | Gets the wrapped COM-object. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [Dispose](M_Spotfire_Dxp_Application_Interop_ComWrapper_Dispose.md) | Implements IDisposable. |
|   | [Dispose(Boolean)](M_Spotfire_Dxp_Application_Interop_ComWrapper_Dispose_1.md) | Implements the IDisposable pattern. |
|   | Equals | Determines whether the specified object is equal to the current object.(Inherited fromObject.) |
|   | Finalize | Allows an object to try to free resources and perform other cleanup operations before it is reclaimed by garbage collection.(Inherited fromObject.) |
|   | GetHashCode | Serves as the default hash function.(Inherited fromObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | [InvokeMethod](M_Spotfire_Dxp_Application_Interop_ComWrapper_InvokeMethod.md) | Invokes the method with the specified methodName on the wrapped COM-object. |
|   | [IsDisposed](M_Spotfire_Dxp_Application_Interop_ComWrapper_IsDisposed.md) | Determines whether this instance is disposed. |
|   | MemberwiseClone | Creates a shallow copy of the current Object.(Inherited fromObject.) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Remarks

---
Inherit this class and add methods that call[InvokeMethod(String, Object)](M_Spotfire_Dxp_Application_Interop_ComWrapper_InvokeMethod.md)to invoke 

            late-bound methods on the wrapped COM object.
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Interop Namespace](N_Spotfire_Dxp_Application_Interop.md)