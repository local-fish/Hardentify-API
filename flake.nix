{
	inputs = {
		nixpkgs.url = "github:nixos/nixpkgs/nixpkgs-unstable";
	};

	outputs = { self, nixpkgs }@inputs:
	let
		system = "x86_64-linux";
		
		pkgs = import inputs.nixpkgs{
			inherit system;
			config.allowUnfree = true;
		};
	in 
	{
		devShells.${system}.default = pkgs.mkShell rec {
			name = "Hardentify-API";
			packages = with pkgs; [
				python313
				uv
				python313Packages.fastapi
				python313Packages.uvicorn
				python313Packages.pillow
				python313Packages.ultralytics
				python313Packages.python-multipart
			];
			shellHook = "tmux -L HardentifyAPI new-session -A -s HardentifyAPI";
			};

		};
	}
